let ws = null;
let callId = 0;
const pending = {};

function wsSend(cmd, params, callback) {
  const id = callId + 1;
  if (!ws || ws.readyState === WebSocket.CONNECTING) {
    console.warn('[ws] send blocked: CONNECTING', {cmd, params});
    callback({ error: "WebSocket not connected (CONNECTING)" });
    return false;
  }
  if (ws.readyState !== WebSocket.OPEN) {
    console.warn('[ws] send blocked: state=' + ws.readyState, {cmd, params});
    callback({ error: `WebSocket closed (state=${ws.readyState})` });
    return false;
  }
  pending[id] = callback;
  callId = id;
  const envelope = {cmd, params: {id, ...params}};
  console.log('[ws] →worker', cmd, 'id=' + id, 'method=' + (params.method || ''), 'keys=' + Object.keys(params).join(','));
  ws.send(JSON.stringify(envelope));
  return true;
}

function arm(method, args=[], kwargs={}) {
  return new Promise((res, rej) => {
    const id = callId + 1;
    console.log('[arm] CLICK arm(' + method + ')', {args, kwargs});
    if (!wsSend('arm.call', {method, args, kwargs}, (r) => {
      if (r.error) {
        console.error('[arm] ERROR arm(' + method + '):', r.error);
        rej(new Error(r.error));
      } else {
        console.log('[arm] OK arm(' + method + '):', r.result);
        res(r.result);
      }
    })) {
      const err = new Error("WebSocket not connected");
      console.error('[arm] BLOCKED arm(' + method + '):', err.message);
      rej(err);
    }
  });
}

function hand(method, args=[], kwargs={}) {
  return new Promise((res, rej) => {
    console.log('[hand] CLICK hand(' + method + ')', {args, kwargs});
    if (!wsSend('hand.call', {method, args, kwargs}, (r) => {
      if (r.error) {
        console.error('[hand] ERROR hand(' + method + '):', r.error);
        rej(new Error(r.error));
      } else {
        console.log('[hand] OK hand(' + method + '):', r.result);
        res(r.result);
      }
    })) {
      const err = new Error("WebSocket not connected");
      console.error('[hand] BLOCKED hand(' + method + '):', err.message);
      rej(err);
    }
  });
}

function connect() {
  const token = window.WS_TOKEN || sessionStorage.getItem('ws_token') || '';
  console.log('[ws] connecting to ws://' + location.host + '/ws?token=' + (token ? token.slice(0,8)+'...' : '(empty)'));
  ws = new WebSocket('ws://' + location.host + '/ws?token=' + encodeURIComponent(token));

  ws.onopen = () => {
    console.log('[ws] ✓ connected (OPEN)');
    startPolling();
  };

  ws.onmessage = (evt) => {
    let msg;
    try {
      msg = JSON.parse(evt.data);
    } catch (e) {
      console.error('[ws] ✗ invalid JSON from worker:', evt.data);
      return;
    }
    const t = msg.type;
    const id = msg.id;
    if (t === 'response') {
      console.log('[ws] ←worker response id=' + id + ':', String(msg.result).slice(0,200));
      const cb = pending[id];
      if (cb) { cb(msg); delete pending[id]; }
      else console.warn('[ws] no pending callback for id=' + id);
    } else if (t === 'error') {
      console.error('[ws] ←worker ERROR id=' + id + ':', msg.error);
      const cb = pending[id];
      if (cb) { cb(msg); delete pending[id]; }
      else console.warn('[ws] no pending callback for error id=' + id);
    } else if (t === 'pong') {
      console.debug('[ws] ←worker pong');
    } else {
      console.log('[ws] ←worker unknown type=' + t + ':', msg);
    }
  };

  ws.onerror = (e) => {
    console.error('[ws] ✗ onerror:', e);
  };

  ws.onclose = (e) => {
    console.warn('[ws] ✗ onclose code=' + e.code + ' reason=' + (e.reason || '(none)'));
    if (e.code === 4002) {
      console.error('[ws] Arm IP not configured → redirect to /settings');
      alert('Arm IP not set. Please configure in Settings.');
      location.href = '/settings';
    } else if (e.code === 4001) {
      console.error('[ws] Auth failed (4001) → redirect to /login');
      location.href = '/login';
    } else {
      console.warn('[ws] disconnected, reconnecting in 3s...');
      setTimeout(connect, 3000);
    }
  };
}

function setStatus(id, text) {
  const el = document.getElementById(id);
  if (el) {
    el.textContent = text;
    console.log('[ui] status.' + id + ' = ' + text);
  } else {
    console.warn('[ui] setStatus: element #' + id + ' not found');
  }
}

let pollInterval = null;
let pollCount = 0;
let lastPollOk = false;

function setLiveIndicator(ok, msg) {
  const el = document.getElementById('live-indicator');
  if (!el) return;
  if (ok) {
    el.textContent = '⚡ Live';
    el.style.color = '#50e945';
  } else {
    el.textContent = '⚠ ' + (msg || 'Offline');
    el.style.color = '#e94560';
  }
}

function startPolling() {
  if (pollInterval) clearInterval(pollInterval);
  console.log('[poll] started (every 500ms)');
  setLiveIndicator(false, 'Connecting...');
  pollInterval = setInterval(async () => {
    pollCount++;
    try {
      const snap = await arm('refresh_state');
      lastPollOk = true;
      if (snap && snap.joints_rad) {
        snap.joints_rad.forEach((val, i) => {
          const el = document.getElementById('lj' + (i + 1));
          if (el) el.textContent = (typeof val === 'number' ? val.toFixed(3) : val);
        });
      }
      if (snap && snap.service_message) setStatus('state-service', snap.service_message);
      setLiveIndicator(true);
    } catch (e) {
      if (lastPollOk) {
        console.warn('[poll] first error:', e.message);
        setLiveIndicator(false, 'Robot offline');
      }
      lastPollOk = false;
    }
  }, 500);
}

document.addEventListener('DOMContentLoaded', () => {
  console.log('[app] DOMContentLoaded, connecting...');
  connect();

  function applyUserSettings() {
    const s = window.USER_SETTINGS || {};
    const side = s.default_side || 'right';
    console.log('[app] applyUserSettings:', s);
    if (side === 'left') {
      document.getElementById('side-l').checked = true;
    } else {
      document.getElementById('side-r').checked = true;
    }
    updateArmIpDisplay(side);
    if (s.model) {
      var modelSel = document.getElementById('model-select');
      if (modelSel) modelSel.value = s.model;
    }
    if (s.iface) {
      var ifaceEl = document.getElementById('iface-input');
      if (ifaceEl) ifaceEl.value = s.iface;
    }
    if (s.arm_class) {
      var classSel = document.getElementById('class-select');
      if (classSel) classSel.value = s.arm_class;
    }
  }

  function updateArmIpDisplay(side) {
    var s = window.USER_SETTINGS || {};
    var armIpEl = document.getElementById('arm-ip');
    if (!armIpEl) { console.warn('[app] arm-ip element not found'); return; }
    var ip = (side === 'left') ? (s.arm_ip_left || '') : (s.arm_ip_right || '');
    armIpEl.value = ip;
    console.log('[app] arm-ip display: side=' + side + ' ip=' + ip);
  }

  var sideRadios = document.querySelectorAll('input[name="side"]');
  sideRadios.forEach(function(r) {
    r.addEventListener('change', function() {
      var side = this.value === 'L' ? 'left' : 'right';
      console.log('[app] side changed to ' + side);
      updateArmIpDisplay(side);
    });
  });

  applyUserSettings();

  const sideL = document.getElementById('side-l');
  const sideR = document.getElementById('side-r');
  const modelSelect = document.getElementById('model-select');
  const ifaceInput = document.getElementById('iface-input');
  const armIpInput = document.getElementById('arm-ip');
  const classSelect = document.getElementById('class-select');

  const btnRefresh = document.getElementById('btn-refresh');
  const btnStop = document.getElementById('btn-stop');
  const btnEnable = document.getElementById('btn-enable');
  const btnDisable = document.getElementById('btn-disable');
  const btnClear = document.getElementById('btn-clear');
  const btnEstop = document.getElementById('btn-estop');
  const btnRecover = document.getElementById('btn-recover');
  const btnStopMotion = document.getElementById('btn-stop-motion');
  const chkCollision = document.getElementById('chk-collision');
  const jointInputs = [1,2,3,4,5,6,7].map(i => document.getElementById('j' + i));
  const applyJoints = document.getElementById('btn-apply-joints');
  const fillJoints = document.getElementById('btn-fill-live');
  const jogStep = document.getElementById('jog-step');
  const jogScale = document.getElementById('jog-scale');
  const jogLin = document.getElementById('jog-lin');
  const jogAng = document.getElementById('jog-ang');
  const chkImpedance = document.getElementById('chk-impedance');
  const jogXm = document.getElementById('jog-x-');
  const jogXp = document.getElementById('jog-x+');
  const jogYm = document.getElementById('jog-y-');
  const jogYp = document.getElementById('jog-y+');
  const jogZm = document.getElementById('jog-z-');
  const jogZp = document.getElementById('jog-z+');

  const servoSeq = document.getElementById('servo-seq');
  const servoSpeed = document.getElementById('servo-speed');
  const servoMaxLin = document.getElementById('servo-max-lin');
  const servoMaxAng = document.getElementById('servo-max-ang');
  const servoMaxAcc = document.getElementById('servo-max-acc');
  const chkServoImp = document.getElementById('chk-servo-imp');
  const btnServoStart = document.getElementById('btn-servo-start');
  const btnServoStop = document.getElementById('btn-servo-stop');

  const rtHz = document.getElementById('rt-hz');
  const rtSegS = document.getElementById('rt-seg-s');
  const rtStateMs = document.getElementById('rt-state-ms');
  const rtSpeed = document.getElementById('rt-speed');
  const btnRtStart = document.getElementById('btn-rt-start');
  const btnRtStop = document.getElementById('btn-rt-stop');

  const btnDragOn = document.getElementById('btn-drag-on');
  const btnDragOff = document.getElementById('btn-drag-off');
  const btnRecStart = document.getElementById('btn-rec-start');
  const btnRecStop = document.getElementById('btn-rec-stop');
  const btnDragSave = document.getElementById('btn-drag-save');
  const btnDragCancel = document.getElementById('btn-drag-cancel');

  const btnOptimize = document.getElementById('btn-optimize');
  const btnParams = document.getElementById('btn-parameters');

  const btnHandConnect = document.getElementById('btn-hand-connect');
  const btnHandDisconnect = document.getElementById('btn-hand-disconnect');
  const btnHandOpen = document.getElementById('btn-hand-open');
  const btnHandClose = document.getElementById('btn-hand-close');
  const btnHandApply = document.getElementById('btn-hand-apply');
  const btnHandRead = document.getElementById('btn-hand-read');
  const handTorque = document.getElementById('hand-torque');
  const handTimeout = document.getElementById('hand-timeout');
  const handSettle = document.getElementById('hand-settle');
  const handNudge = document.getElementById('hand-nudge');
  const chkSendTorque = document.getElementById('chk-send-torque');
  const handSliders = [1,2,3,4,5,6,7].map(i => document.getElementById('angle' + i));
  const handNote = document.getElementById('pose-note');
  const btnHandSavePose = document.getElementById('btn-hand-save');
  const btnHandRefreshPoses = document.getElementById('btn-hand-refresh');
  const posesListbox = document.getElementById('poses-listbox');
  const btnLoadPose = document.getElementById('btn-load-pose');
  const btnLoadApplyPose = document.getElementById('btn-load-apply-pose');
  const btnDeletePose = document.getElementById('btn-delete-pose');
  const handSeq = document.getElementById('pose-seq');
  const btnHandSeqRun = document.getElementById('btn-hand-seq-run');

  /* ── Arm: Refresh & Stop ── */
  if (btnRefresh) btnRefresh.addEventListener('click', async () => {
    console.log('[arm] btn-refresh clicked');
    try {
      const snap = await arm('refresh_state');
      setStatus('status-arm-ops', snap && snap.service_message ? snap.service_message : 'ok');
    } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  if (btnStop) btnStop.addEventListener('click', async () => {
    console.log('[arm] btn-stop clicked');
    try { await arm('stop_motion'); setStatus('status-arm-ops', 'stopped'); } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  /* ── Arm: Enable / Disable ── */
  if (btnEnable) btnEnable.addEventListener('click', async () => {
    console.log('[arm] btn-enable clicked');
    try {
      await arm('set_enabled', [true]);
      setStatus('status-arm-ops', 'enabled');
    } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  if (btnDisable) btnDisable.addEventListener('click', async () => {
    console.log('[arm] btn-disable clicked');
    try {
      await arm('set_enabled', [false]);
      setStatus('status-arm-ops', 'disabled');
    } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  /* ── Arm: Clear / E-Stop / Recover ── */
  if (btnClear) btnClear.addEventListener('click', async () => {
    console.log('[arm] btn-clear clicked');
    try { await arm('clear_errors'); setStatus('status-arm-ops', 'cleared'); } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  if (btnEstop) btnEstop.addEventListener('click', async () => {
    console.log('[arm] btn-estop clicked');
    try { await arm('set_estop', [true]); setStatus('status-arm-ops', 'estop'); } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  if (btnRecover) btnRecover.addEventListener('click', async () => {
    console.log('[arm] btn-recover clicked');
    try { await arm('set_estop', [false]); setStatus('status-arm-ops', 'recovered'); } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  if (btnStopMotion) btnStopMotion.addEventListener('click', async () => {
    console.log('[arm] btn-stop-motion clicked');
    try { await arm('stop_motion'); setStatus('status-arm-ops', 'stopped'); } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  if (chkCollision) chkCollision.addEventListener('change', async () => {
    console.log('[arm] chk-collision changed checked=' + chkCollision.checked);
    try {
      await arm('set_collision_detection', [chkCollision.checked]);
      setStatus('status-arm-ops', chkCollision.checked ? 'collision on' : 'collision off');
    } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  /* ── Arm: Joints ── */
  if (applyJoints) applyJoints.addEventListener('click', async () => {
    const joints = jointInputs.map(el => el ? parseFloat(el.value) : 0);
    console.log('[arm] btn-apply-joints clicked joints=' + JSON.stringify(joints));
    try { await arm('goto_joint_positions', [joints]); setStatus('status-arm-ops', 'moving'); } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  if (fillJoints) fillJoints.addEventListener('click', async () => {
    console.log('[arm] btn-fill-live clicked');
    try {
      const snap = await arm('refresh_state');
      if (snap && snap.joints_rad) {
        snap.joints_rad.forEach((val, i) => {
          const el = document.getElementById('j' + (i + 1));
          if (el) el.value = (typeof val === 'number' ? val.toFixed(4) : val);
        });
      }
    } catch (e) { setStatus('status-arm-ops', 'error: ' + e.message); }
  });

  /* ── World Jog ── */
  function jog(axis, dir) {
    const step = parseFloat(jogStep?.value || 1);
    const scale = parseFloat(jogScale?.value || 0.35);
    const lin = parseFloat(jogLin?.value || 50);
    const ang = parseFloat(jogAng?.value || 20);
    const imp = !!chkImpedance?.checked;
    console.log('[arm] world_jog axis=' + axis + ' dir=' + dir + ' step=' + step + ' scale=' + scale + ' imp=' + imp);
    arm('world_jog', [], {axis, direction: dir, step_mm: step, scale, max_linear_velocity: lin, max_angular_velocity: ang, use_impedance: imp}).catch(e => {
      console.error('[arm] world_jog error:', e.message);
    });
  }

  if (jogXm) jogXm.addEventListener('click', () => jog('x', -1));
  if (jogXp) jogXp.addEventListener('click', () => jog('x', 1));
  if (jogYm) jogYm.addEventListener('click', () => jog('y', -1));
  if (jogYp) jogYp.addEventListener('click', () => jog('y', 1));
  if (jogZm) jogZm.addEventListener('click', () => jog('z', -1));
  if (jogZp) jogZp.addEventListener('click', () => jog('z', 1));

  /* ── Servo Mode ── */
  if (btnServoStart) btnServoStart.addEventListener('click', async () => {
    const speed = parseFloat(servoSpeed?.value || 50);
    const maxLin = parseFloat(servoMaxLin?.value || 50);
    const maxAng = parseFloat(servoMaxAng?.value || 20);
    const maxAcc = parseFloat(servoMaxAcc?.value || 100);
    const imp = !!chkServoImp?.checked;
    const seqVal = (servoSeq?.value || '0').trim();
    console.log('[arm] btn-servo-start: seq=' + seqVal + ' speed=' + speed + ' maxLin=' + maxLin + ' maxAng=' + maxAng + ' imp=' + imp);
    try {
      await arm('servo_move_segment', [], {seq: seqVal, speed, max_linear_velocity: maxLin, max_angular_velocity: maxAng, max_accel: maxAcc, use_impedance: imp});
      setStatus('status-servo', 'running');
    } catch (e) { setStatus('status-servo', 'error: ' + e.message); }
  });

  if (btnServoStop) btnServoStop.addEventListener('click', async () => {
    console.log('[arm] btn-servo-stop clicked');
    try { await arm('stop_motion'); setStatus('status-servo', 'stopped'); } catch (e) { setStatus('status-servo', 'error: ' + e.message); }
  });

  /* ── RT Follow ── */
  if (btnRtStart) btnRtStart.addEventListener('click', async () => {
    const hz = parseInt(rtHz?.value || 125);
    const segS = parseFloat(rtSegS?.value || 0.1);
    const stateMs = parseInt(rtStateMs?.value || 100);
    const speed = parseFloat(rtSpeed?.value || 100);
    console.log('[arm] btn-rt-start: hz=' + hz + ' segS=' + segS + ' stateMs=' + stateMs + ' speed=' + speed);
    try {
      await arm('rt_follow_start', [], {seq: '0', hz, seg_s: segS, state_ms: stateMs, speed_pct: speed});
      setStatus('status-drag', 'running');
    } catch (e) { setStatus('status-drag', 'error: ' + e.message); }
  });

  if (btnRtStop) btnRtStop.addEventListener('click', async () => {
    console.log('[arm] btn-rt-stop clicked');
    try { await arm('rt_follow_stop'); setStatus('status-drag', 'stopped'); } catch (e) { setStatus('status-drag', 'error: ' + e.message); }
  });

  /* ── Drag (not implemented) ── */
  if (btnDragOn) btnDragOn.addEventListener('click', async () => {
    console.log('[arm] btn-drag-on clicked');
    try { await arm('drag_on', [], {}); setStatus('status-drag', 'on'); } catch (e) { setStatus('status-drag', 'error: ' + e.message); }
  });
  if (btnDragOff) btnDragOff.addEventListener('click', async () => {
    console.log('[arm] btn-drag-off clicked');
    try { await arm('drag_off', [], {}); setStatus('status-drag', 'off'); } catch (e) { setStatus('status-drag', 'error: ' + e.message); }
  });
  if (btnRecStart) btnRecStart.addEventListener('click', async () => {
    console.log('[arm] btn-rec-start clicked');
    try { await arm('rec_start', [], {}); setStatus('status-drag', 'recording'); } catch (e) { setStatus('status-drag', 'error: ' + e.message); }
  });
  if (btnRecStop) btnRecStop.addEventListener('click', async () => {
    console.log('[arm] btn-rec-stop clicked');
    try { await arm('rec_stop', [], {}); setStatus('status-drag', 'stopped'); } catch (e) { setStatus('status-drag', 'error: ' + e.message); }
  });
  if (btnDragSave) btnDragSave.addEventListener('click', async () => {
    const name = document.getElementById('drag-name')?.value || 'default';
    console.log('[arm] btn-drag-save clicked name=' + name);
    try {
      const r = await arm('drag_save', [], {name});
      setStatus('status-drag', r && r.result ? r.result : 'saved');
    } catch (e) { setStatus('status-drag', 'error: ' + e.message); }
  });
  if (btnDragCancel) btnDragCancel.addEventListener('click', async () => {
    console.log('[arm] btn-drag-cancel clicked');
    try {
      const r = await arm('drag_cancel', [], {});
      setStatus('status-drag', r && r.result ? r.result : 'cancelled');
    } catch (e) { setStatus('status-drag', 'error: ' + e.message); }
  });

  /* ── Comfort ── */
  if (btnOptimize) btnOptimize.addEventListener('click', async () => {
    console.log('[arm] btn-optimize clicked');
    try {
      await arm('optimize_joint_comfort', [], {});
      setStatus('status-comfort', 'optimized');
    } catch (e) { setStatus('status-comfort', 'error: ' + e.message); }
  });

  if (btnParams) btnParams.addEventListener('click', async () => {
    const margin = parseFloat(document.getElementById('comfort-margin')?.value || 0.1);
    console.log('[arm] btn-parameters clicked margin=' + margin);
    try {
      await arm('optimize_joint_comfort', [], {margin});
      setStatus('status-comfort', 'optimized');
    } catch (e) { setStatus('status-comfort', 'error: ' + e.message); }
  });

  /* ── Hand helpers ── */
  function handConfig() {
    const side = (sideL && sideL.checked) ? 'left' : 'right';
    const model = modelSelect?.value || 'o6';
    const iface = ifaceInput?.value || 'can0';
    const timeout_ms = parseFloat(handTimeout?.value || 5) * 1000;
    const settle_ms = parseFloat(handSettle?.value || 0.5) * 1000;
    const torque_limit = parseFloat(handTorque?.value || 500);
    const send_torque_first = !!chkSendTorque?.checked;
    return { side, model, iface, timeout_ms, settle_ms, torque_limit, send_torque_first };
  }

  function showHandError(e) {
    setStatus('status-hand', 'error: ' + (e.message || String(e)));
  }

  /* ── Hand: Connect / Disconnect ── */
  if (btnHandConnect) btnHandConnect.addEventListener('click', async () => {
    const cfg = handConfig();
    console.log('[hand] btn-hand-connect clicked', cfg);
    try {
      await hand('connect', [], cfg);
      setStatus('status-hand', 'connected');
    } catch (e) { showHandError(e); }
  });

  if (btnHandDisconnect) btnHandDisconnect.addEventListener('click', async () => {
    console.log('[hand] btn-hand-disconnect clicked');
    try {
      await hand('disconnect', [], {});
      setStatus('status-hand', 'disconnected');
    } catch (e) { showHandError(e); }
  });

  /* ── Hand: Open / Close ── */
  if (btnHandOpen) btnHandOpen.addEventListener('click', async () => {
    console.log('[hand] btn-hand-open clicked');
    try {
      await hand('open', [], handConfig());
      setStatus('status-hand', 'opened');
    } catch (e) { showHandError(e); }
  });

  if (btnHandClose) btnHandClose.addEventListener('click', async () => {
    console.log('[hand] btn-hand-close clicked');
    try {
      await hand('close', [], handConfig());
      setStatus('status-hand', 'closed');
    } catch (e) { showHandError(e); }
  });

  /* ── Hand: Apply / Read ── */
  if (btnHandApply) btnHandApply.addEventListener('click', async () => {
    const angles = handSliders.map(el => el ? parseFloat(el.value) : 0);
    console.log('[hand] btn-hand-apply clicked angles=' + JSON.stringify(angles));
    try {
      await hand('apply_angles', [], { ...handConfig(), angles });
      setStatus('status-hand', 'applied');
    } catch (e) { showHandError(e); }
  });

  if (btnHandRead) btnHandRead.addEventListener('click', async () => {
    console.log('[hand] btn-hand-read clicked');
    try {
      const angles = await hand('readback_angles', [], handConfig());
      if (angles) {
        angles.forEach((val, i) => {
          const el = handSliders[i];
          if (el) { el.value = val; }
          const valEl = document.getElementById('angle-val' + (i + 1));
          if (valEl) valEl.textContent = val;
        });
      }
      setStatus('status-hand', 'read');
    } catch (e) { showHandError(e); }
  });

  /* ── Hand: Save Pose ── */
  if (btnHandSavePose) btnHandSavePose.addEventListener('click', async () => {
    const name = document.getElementById('pose-name-input')?.value || 'pose';
    const note = handNote?.value || '';
    const angles = handSliders.map(el => el ? parseFloat(el.value) : 0);
    console.log('[hand] btn-hand-save clicked name=' + name + ' angles=' + JSON.stringify(angles));
    try {
      await hand('save_pose', [], { ...handConfig(), name, note, angles });
      setStatus('status-hand', 'saved');
    } catch (e) { showHandError(e); }
  });

  /* ── Hand: Refresh / Load / Delete ── */
  if (btnHandRefreshPoses) btnHandRefreshPoses.addEventListener('click', async () => {
    const cfg = handConfig();
    console.log('[hand] btn-hand-refresh clicked model=' + cfg.model + ' side=' + cfg.side);
    try {
      const poses = await hand('list_pose_files', [], { model: cfg.model, side: cfg.side });
      if (posesListbox) {
        posesListbox.innerHTML = '';
        if (poses) {
          poses.forEach(p => {
            const opt = document.createElement('option');
            opt.value = p.id;
            opt.textContent = p.name;
            posesListbox.appendChild(opt);
          });
        }
      }
      setStatus('status-hand', 'refreshed ' + (poses ? poses.length + ' poses' : '0'));
    } catch (e) { showHandError(e); }
  });

  if (btnLoadPose) btnLoadPose.addEventListener('click', async () => {
    const id = posesListbox?.value;
    if (!id) { console.warn('[hand] btn-load-pose: no pose selected'); return; }
    console.log('[hand] btn-load-pose clicked id=' + id);
    try {
      const pose = await hand('load_pose', [], { id: parseInt(id), ...handConfig() });
      if (pose && pose.angles) {
        pose.angles.forEach((val, i) => {
          const el = handSliders[i];
          if (el) { el.value = val; }
          const valEl = document.getElementById('angle-val' + (i + 1));
          if (valEl) valEl.textContent = val;
        });
      }
      setStatus('status-hand', 'loaded');
    } catch (e) { showHandError(e); }
  });

  if (btnLoadApplyPose) btnLoadApplyPose.addEventListener('click', async () => {
    const id = posesListbox?.value;
    if (!id) { console.warn('[hand] btn-load-apply-pose: no pose selected'); return; }
    console.log('[hand] btn-load-apply-pose clicked id=' + id);
    try {
      const pose = await hand('load_pose', [], { id: parseInt(id), ...handConfig() });
      if (pose && pose.angles) {
        await hand('apply_angles', [], { ...handConfig(), angles: pose.angles });
        setStatus('status-hand', 'loaded+applied');
      }
    } catch (e) { showHandError(e); }
  });

  if (btnDeletePose) btnDeletePose.addEventListener('click', async () => {
    const id = posesListbox?.value;
    if (!id) { console.warn('[hand] btn-delete-pose: no pose selected'); return; }
    console.log('[hand] btn-delete-pose clicked id=' + id);
    try {
      await hand('delete_pose', [], { id: parseInt(id), ...handConfig() });
      setStatus('status-hand', 'deleted');
    } catch (e) { showHandError(e); }
  });

  if (btnHandSeqRun) btnHandSeqRun.addEventListener('click', async () => {
    const seq = handSeq?.value || '';
    console.log('[hand] btn-hand-seq-run clicked seq=' + seq);
    try {
      const r = await hand('seq_run', [], { seq });
      setStatus('status-hand', r && r.result ? r.result : 'done');
    } catch (e) { showHandError(e); }
  });

  console.log('[app] all handlers registered, ready');
});
