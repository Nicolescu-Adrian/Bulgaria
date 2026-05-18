Terminal 1:
roslaunch ardrone_gazebo single_drone.launch

Terminal 2:
roslaunch actions_quiz actions_launch.launch

Terminal 3:
rostopic echo /server_zbor_drona/feedback

Terminal 4 (TAKEOFF):
rostopic pub /server_zbor_drona/goal actions_quiz/ZborDronaActionGoal "header:
  seq: 0
  stamp:
    secs: 0
    nsecs: 0
  frame_id: ''
goal_id:
  stamp:
    secs: 0
    nsecs: 0
  id: ''
goal:
  comanda_zbor: 'TAKEOFF'"

Terminal 4 (LAND):
rostopic pub /server_zbor_drona/goal actions_quiz/ZborDronaActionGoal "header:
  seq: 0
  stamp:
    secs: 0
    nsecs: 0
  frame_id: ''
goal_id:
  stamp:
    secs: 0
    nsecs: 0
  id: ''
goal:
  comanda_zbor: 'LAND'"
