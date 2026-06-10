#! /usr/bin/env python3

import rospy
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

def callback(msg):
    move = Twist()
    
    STANGA = msg.ranges[90]
    DREAPTA = msg.ranges[270]
    FATA = msg.ranges[0]



 
    if FATA > 1.0:
        move.linear.x = 0.2
        move.angular.z = 0.0
        rospy.loginfo("Liber in fata. Merg inainte.")
    
    if FATA < 1.0:
        move.linear.x = 0.0
        move.angular.z = 0.5
        rospy.loginfo("Obstacol in fata. Virez stanga.")
        
    if DREAPTA < 1.0:
        move.linear.x = 0.0
        move.angular.z = 0.5
        rospy.loginfo("Obstacol in dreapta. Virez stanga.")

    if STANGA < 1.0:
        move.linear.x = 0.0
        move.angular.z = -0.5
        rospy.loginfo("Obstacol in stanga. Virez dreapta.")

    pub.publish(move)

if __name__ == '__main__':
    rospy.init_node('topics_quiz_node')
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)
    sub = rospy.Subscriber('/scan', LaserScan, callback)
    rospy.spin()
