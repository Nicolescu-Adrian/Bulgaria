#!/usr/bin/env python
import rospy
from geometry_msgs.msg import Twist
from services_quiz.srv import MoveInTriangle, MoveInTriangleResponse
import math

def callback(request):
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=1)
    move = Twist()
    rate = rospy.Rate(10)
    
    for r in range(request.repetitions):
        for i in range(3):
            move.linear.x = 0.2
            move.angular.z = 0
            start = rospy.get_time()
            while rospy.get_time() - start < (request.side / 0.2):
                pub.publish(move)
                rate.sleep()
            
            move.linear.x = 0
            pub.publish(move)
            rospy.sleep(0.5)
            
            move.angular.z = 0.4
            start = rospy.get_time()
            while rospy.get_time() - start < (2.094 / 0.4):
                pub.publish(move)
                rate.sleep()
                
            move.angular.z = 0
            pub.publish(move)
            rospy.sleep(0.5)
            
    move.linear.x = 0
    move.angular.z = 0
    pub.publish(move)
    return MoveInTriangleResponse(success=True)

if __name__ == "__main__":
    rospy.init_node('triangle_server_node')
    rospy.Service('/move_in_triangle', MoveInTriangle, callback)
    rospy.spin()
