#! /usr/bin/env python3
import rospy
import actionlib
from std_msgs.msg import Empty
from actions_quiz.msg import ZborDronaAction, ZborDronaFeedback, ZborDronaResult

class ServerZborDrona(object):
    def __init__(self):
        self.pub_takeoff = rospy.Publisher('/ardrone/takeoff', Empty, queue_size=1)
        self.pub_land = rospy.Publisher('/ardrone/land', Empty, queue_size=1)

        self._feedback = ZborDronaFeedback()
        self._result = ZborDronaResult()

        self._as = actionlib.SimpleActionServer("server_zbor_drona", ZborDronaAction, self.goal_callback, False)
        self._as.start()

    def goal_callback(self, goal):
        rate = rospy.Rate(1)
        success = True

        if goal.comanda_zbor == "TAKEOFF":
            self.pub_takeoff.publish(Empty())
            
            for i in range(4):
                if self._as.is_preempt_requested():
                    self._as.set_preempted()
                    success = False
                    break
                self._feedback.actiune_curenta = "take off"
                self._as.publish_feedback(self._feedback)
                rate.sleep()

        elif goal.comanda_zbor == "LAND":
            self.pub_land.publish(Empty())
            
            for i in range(4):
                if self._as.is_preempt_requested():
                    self._as.set_preempted()
                    success = False
                    break
                self._feedback.actiune_curenta = "landing"
                self._as.publish_feedback(self._feedback)
                rate.sleep()

        if success:
            self._as.set_succeeded(self._result)

if __name__ == '__main__':
    rospy.init_node('nod_server_drona')
    ServerZborDrona()
    rospy.spin()
