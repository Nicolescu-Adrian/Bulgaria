import rospy
from turtlebot_make_triangle.srv import MoveInTriangle, MoveInTriangleRequest
import sys

rospy.init_node('service_client')
rospy.wait_for_service('/move_in_triangle')
move_in_triangle_service = rospy.ServiceProxy('/move_in_triangle', MoveInTriangle)
move_in_triangle_object = MoveInTriangleRequest()

result = move_in_triangle_service(move_in_triangle_object)

