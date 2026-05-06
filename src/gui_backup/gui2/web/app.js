let ws = null;
let callId = 0;
const pending = {};

function connect() {
  const token = window.WS_TOKEN || sessionStorage.getItem('ws_token') || '';
  ws = new WebSocket(`ws://${location.host}/ws?token=${encodeURIComponent(token)}`);
  ws.onopen = () => console.log('WS connected');
  ws.onmessage = (evt) => {
    const msg = JSON.parse(evt.data);
    if (msg.type === 'response' || msg.type === 'error') {
      const cb = pending[msg.id];
      if (cb) { cb(msg); delete pending[msg.id]; }
    } else if (msg.type === 'pong') {
    }
  };
  ws.onclose = (e) => {
    if (e.code === 4002) {
      alert('Arm IP not set. Please configure in Settings.');
      location.href = '/settings';
    } else {
      setTimeout(connect, 3000);
    }
  };
}

function send(cmd, params, callback) {
  const id = ++callId;
  pending[id] = callback;
  ws.send(JSON.stringify({cmd, params: {id, ...params}}));
}

function arm(method, kwargs={}) {
  return new Promise((res, rej) => send('arm.call', {method, kwargs}, (r) => r.error ? rej(new Error(r.error)) : res(r.result)));
}
function hand(method, kwargs={}) {
  return new Promise((res, rej) => send('hand.call', {method, kwargs}, (r) => r.error ? rej(new Error(r.error)) : res(r.result)));
}

function setStatus(id, text) {
  const el = document.getElementById(id);
  if (el) el.textContent = text;
}

let pollInterval = null;

function startPolling() {
  if (pollInterval) clearInterval(pollInterval);
  pollInterval = setInterval(async () => {
    try {
      const state = await arm('get_state');
      if (state.joints) {
        state.joints.forEach((val, i) => {
          const el = document.getElementById(`joint-${i}`);
          if (el) el.value = val;
        });
      }
      if (state.arm_state) setStatus('status-arm', state.arm_state);
      if (state.world_state) setStatus('status-world', state.world_state);
    } catch (e) {}
  }, 500);
}

document.addEventListener('DOMContentLoaded', () => {
  connect();

  const sideL = document.getElementById('side-l');
  const sideR = document.getElementById('side-r');
  const modelSelect = document.getElementById('model-select');
  const ifaceInput = document.getElementById('iface-input');
  const armIpInput = document.getElementById('arm-ip-input');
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
  const jointInputs = [0,1,2,3,4,5,6].map(i => document.getElementById(`joint-${i}`));
  const applyJoints = document.getElementById('apply-joints');
  const fillJoints = document.getElementById('fill-joints');
  const stepInput = document.getElementById('step-input');
  const scaleInput = document.getElementById('scale-input');
  const linInput = document.getElementById('lin-input');
  const angInput = document.getElementById('ang-input');
  const chkImpedance = document.getElementById('chk-impedance');
  const jogXm = document.getElementById('jog-x-');
  const jogXp = document.getElementById('jog-x+');
  const jogYm = document.getElementById('jog-y-');
  const jogYp = document.getElementById('jog-y+');
  const jogZm = document.getElementById('jog-z-');
  const jogZp = document.getElementById('jog-z+');
  const armIdInput = document.getElementById('arm-id-input');
  const armSpeedInput = document.getElementById('arm-speed-input');
  const armSeqInput = document.getElementById('arm-seq-input');
  const armList = document.getElementById('arm-list');
  const btnRecord = document.getElementById('btn-record');
  const btnPrev = document.getElementById('btn-prev');
  const btnNext = document.getElementById('btn-next');
  const btnMoveto = document.getElementById('btn-moveto');
  const btnRun = document.getElementById('btn-run');
  const btnDelete = document.getElementById('btn-delete');
  const btnSaveJson = document.getElementById('btn-save-json');
  const btnLoadJson = document.getElementById('btn-load-json');
  const btnRefreshPresets = document.getElementById('btn-refresh-presets');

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
  const dragName = document.getElementById('drag-name');
  const btnDragOn = document.getElementById('btn-drag-on');
  const btnDragOff = document.getElementById('btn-drag-off');
  const btnRecStart = document.getElementById('btn-rec-start');
  const btnRecStop = document.getElementById('btn-rec-stop');
  const btnDragSave = document.getElementById('btn-drag-save');
  const btnDragCancel = document.getElementById('btn-drag-cancel');
  const btnComfort = document.getElementById('btn-comfort');
  const btnComfortParams = document.getElementById('btn-comfort-params');

  const btnHandConnect = document.getElementById('btn-hand-connect');
  const btnHandDisconnect = document.getElementById('btn-hand-disconnect');
  const btnHandOpen = document.getElementById('btn-hand-open');
  const btnHandClose = document.getElementById('btn-hand-close');
  const btnHandApply = document.getElementById('btn-hand-apply');
  const btnHandRead = document.getElementById('btn-hand-read');
  const torqueInput = document.getElementById('torque-input');
  const timeoutInput = document.getElementById('timeout-input');
  const settleInput = document.getElementById('settle-input');
  const nudgeInput = document.getElementById('nudge-input');
  const chkTorqueFirst = document.getElementById('chk-torque-first');
  const handSliders = [0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15].map(i => document.getElementById(`hand-slider-${i}`));
  const handNote = document.getElementById('hand-note');
  const btnHandSavePose = document.getElementById('btn-hand-save-pose');
  const btnHandRefreshPoses = document.getElementById('btn-hand-refresh-poses');
  const poseList = document.getElementById('pose-list');
  const btnLoadPose = document.getElementById('btn-load-pose');
  const btnLoadApplyPose = document.getElementById('btn-load-apply-pose');
  const btnDeletePose = document.getElementById('btn-delete-pose');
  const handSeq = document.getElementById('hand-seq');
  const btnHandSeqRun = document.getElementById('btn-hand-seq-run');

  if (btnRefresh) btnRefresh.addEventListener('click', async () => {
    try {
      await arm('get_state');
      setStatus('status-service', 'ok');
    } catch (e) { setStatus('status-service', 'error'); }
  });

  if (btnStop) btnStop.addEventListener('click', async () => {
    try { await arm('stop_motion'); } catch (e) {}
  });

  if (btnEnable) btnEnable.addEventListener('click', async () => {
    try {
      await arm('enable');
      setStatus('status-arm', 'enabled');
    } catch (e) { setStatus('status-arm', 'error'); }
  });

  if (btnDisable) btnDisable.addEventListener('click', async () => {
    try {
      await arm('disable');
      setStatus('status-arm', 'disabled');
    } catch (e) { setStatus('status-arm', 'error'); }
  });

  if (btnClear) btnClear.addEventListener('click', async () => {
    try { await arm('clear_errors'); } catch (e) {}
  });

  if (btnEstop) btnEstop.addEventListener('click', async () => {
    try { await arm('estop'); } catch (e) {}
  });

  if (btnRecover) btnRecover.addEventListener('click', async () => {
    try { await arm('recover'); } catch (e) {}
  });

  if (btnStopMotion) btnStopMotion.addEventListener('click', async () => {
    try { await arm('stop_motion'); } catch (e) {}
  });

  if (applyJoints) applyJoints.addEventListener('click', async () => {
    const joints = jointInputs.map(el => el ? parseFloat(el.value) : 0);
    try { await arm('move_joints', {joints}); } catch (e) {}
  });

  if (fillJoints) fillJoints.addEventListener('click', async () => {
    try {
      const state = await arm('get_state');
      if (state.joints) {
        state.joints.forEach((val, i) => {
          const el = document.getElementById(`joint-${i}`);
          if (el) el.value = val;
        });
      }
    } catch (e) {}
  });

  function jog(axis, dir) {
    const step = parseFloat(stepInput?.value || 1);
    const scale = parseFloat(scaleInput?.value || 0.5);
    const lin = parseFloat(linInput?.value || 50);
    const ang = parseFloat(angInput?.value || 20);
    const imp = !!chkImpedance?.checked;
    arm('world_jog', {axis, direction: dir, step_mm: step, scale, max_linear_velocity: lin, max_angular_velocity: ang, use_impedance: imp}).catch(() => {});
  }

  if (jogXm) jogXm.addEventListener('click', () => jog('x', -1));
  if (jogXp) jogXp.addEventListener('click', () => jog('x', 1));
  if (jogYm) jogYm.addEventListener('click', () => jog('y', -1));
  if (jogYp) jogYp.addEventListener('click', () => jog('y', 1));
  if (jogZm) jogZm.addEventListener('click', () => jog('z', -1));
  if (jogZp) jogZp.addEventListener('click', () => jog('z', 1));

  if (btnServoStart) btnServoStart.addEventListener('click', async () => {
    const seq = parseInt(servoSeq?.value || 0);
    const speed = parseFloat(servoSpeed?.value || 50);
    const maxLin = parseFloat(servoMaxLin?.value || 50);
    const maxAng = parseFloat(servoMaxAng?.value || 20);
    const maxAcc = parseFloat(servoMaxAcc?.value || 100);
    const imp = !!chkServoImp?.checked;
    try {
      await arm('servo_move_segment', {seq, speed, max_linear_velocity: maxLin, max_angular_velocity: maxAng, max_accel: maxAcc, use_impedance: imp});
      setStatus('status-servo', 'running');
    } catch (e) { setStatus('status-servo', 'error'); }
  });

  if (btnServoStop) btnServoStop.addEventListener('click', async () => {
    try { await arm('servo_stop'); setStatus('status-servo', 'stopped'); } catch (e) {}
  });

  if (btnRtStart) btnRtStart.addEventListener('click', async () => {
    const hz = parseInt(rtHz?.value || 100);
    const segS = parseFloat(rtSegS?.value || 0.1);
    const stateMs = parseInt(rtStateMs?.value || 100);
    const speed = parseFloat(rtSpeed?.value || 50);
    try {
      await arm('rt_follow_start', {seq: 0, hz, seg_s: segS, state_ms: stateMs, speed_pct: speed});
      setStatus('status-drag', 'running');
    } catch (e) { setStatus('status-drag', 'error'); }
  });

  if (btnRtStop) btnRtStop.addEventListener('click', async () => {
    try { await arm('rt_follow_stop'); setStatus('status-drag', 'stopped'); } catch (e) {}
  });

  if (btnDragOn) btnDragOn.addEventListener('click', async () => {
    try { await arm('drag_on'); setStatus('status-drag', 'on'); } catch (e) {}
  });

  if (btnDragOff) btnDragOff.addEventListener('click', async () => {
    try { await arm('drag_off'); setStatus('status-drag', 'off'); } catch (e) {}
  });

  if (btnRecStart) btnRecStart.addEventListener('click', async () => {
    try { await arm('rec_start'); setStatus('status-drag', 'recording'); } catch (e) {}
  });

  if (btnRecStop) btnRecStop.addEventListener('click', async () => {
    try { await arm('rec_stop'); setStatus('status-drag', 'stopped'); } catch (e) {}
  });

  if (btnDragSave) btnDragSave.addEventListener('click', async () => {
    const name = dragName?.value || 'default';
    try { await arm('drag_save', {name}); } catch (e) {}
  });

  if (btnDragCancel) btnDragCancel.addEventListener('click', async () => {
    try { await arm('drag_cancel'); setStatus('status-drag', 'cancelled'); } catch (e) {}
  });

  if (btnComfort) btnComfort.addEventListener('click', async () => {
    try { await arm('optimize_joint_comfort', {}); setStatus('status-comfort', 'optimized'); } catch (e) { setStatus('status-comfort', 'error'); }
  });

  if (btnComfortParams) btnComfortParams.addEventListener('click', async () => {
    const margin = parseFloat(document.getElementById('comfort-margin')?.value || 0.1);
    try { await arm('optimize_joint_comfort', {margin}); setStatus('status-comfort', 'optimized'); } catch (e) {}
  });

  if (btnHandConnect) btnHandConnect.addEventListener('click', async () => {
    const side = (sideL && sideL.checked) ? 'left' : 'right';
    const model = modelSelect?.value || 'o6';
    const iface = ifaceInput?.value || 'can0';
    try {
      await hand('connect', {side, model, iface});
      setStatus('status-hand', 'connected');
    } catch (e) { setStatus('status-hand', 'error'); }
  });

  if (btnHandDisconnect) btnHandDisconnect.addEventListener('click', async () => {
    try { await hand('disconnect'); setStatus('status-hand', 'disconnected'); } catch (e) {}
  });

  if (btnHandOpen) btnHandOpen.addEventListener('click', async () => {
    try { await hand('open'); } catch (e) {}
  });

  if (btnHandClose) btnHandClose.addEventListener('click', async () => {
    try { await hand('close'); } catch (e) {}
  });

  if (btnHandApply) btnHandApply.addEventListener('click', async () => {
    const angles = handSliders.map(el => el ? parseFloat(el.value) : 0);
    try { await hand('apply_angles', {angles}); } catch (e) {}
  });

  if (btnHandRead) btnHandRead.addEventListener('click', async () => {
    try {
      const angles = await hand('get_angles');
      if (angles) {
        angles.forEach((val, i) => {
          const el = handSliders[i];
          if (el) el.value = val;
        });
      }
      setStatus('status-hand', 'read');
    } catch (e) {}
  });

  if (btnHandSavePose) btnHandSavePose.addEventListener('click', async () => {
    const name = document.getElementById('pose-name-input')?.value || 'pose';
    const note = handNote?.value || '';
    const angles = handSliders.map(el => el ? parseFloat(el.value) : 0);
    try { await hand('save_pose', {name, note, angles}); } catch (e) {}
  });

  if (btnHandRefreshPoses) btnHandRefreshPoses.addEventListener('click', async () => {
    try {
      const poses = await hand('list_poses');
      if (poseList) {
        poseList.innerHTML = '';
        if (poses) {
          poses.forEach(p => {
            const opt = document.createElement('option');
            opt.value = p.id;
            opt.textContent = p.name;
            poseList.appendChild(opt);
          });
        }
      }
    } catch (e) {}
  });

  if (btnLoadPose) btnLoadPose.addEventListener('click', async () => {
    const id = poseList?.value;
    if (!id) return;
    try {
      const pose = await hand('load_pose', {id: parseInt(id)});
      if (pose && pose.angles) {
        pose.angles.forEach((val, i) => {
          const el = handSliders[i];
          if (el) el.value = val;
        });
      }
    } catch (e) {}
  });

  if (btnLoadApplyPose) btnLoadApplyPose.addEventListener('click', async () => {
    const id = poseList?.value;
    if (!id) return;
    try {
      const pose = await hand('load_pose', {id: parseInt(id)});
      if (pose && pose.angles) {
        await hand('apply_angles', {angles: pose.angles});
      }
    } catch (e) {}
  });

  if (btnDeletePose) btnDeletePose.addEventListener('click', async () => {
    const id = poseList?.value;
    if (!id) return;
    try { await hand('delete_pose', {id: parseInt(id)}); } catch (e) {}
  });

  if (btnHandSeqRun) btnHandSeqRun.addEventListener('click', async () => {
    const seq = handSeq?.value || '';
    try { await hand('seq_run', {seq}); } catch (e) {}
  });

  startPolling();
});
