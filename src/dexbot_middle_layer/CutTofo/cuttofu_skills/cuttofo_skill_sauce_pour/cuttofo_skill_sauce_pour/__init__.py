"""
CutTofo left-arm sauce pouring skill package.

5-stage workflow:
  A. Grasp bottle (teach trajectory replay)
  B-a. Lift vertically (Cartesian move along base Y-)
  B-b. Move to pouring pose (vision lock tofu + IK solve + flange target conversion)
  C. Squeeze sauce (O6 periodic squeeze-release cycles)
  D. Return bottle (reverse replay + release)
  E. Return to home pose
"""

__version__ = "0.1.0"
