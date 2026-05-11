#!/usr/bin/env python
import rospy
from services_quiz.srv import MoveInTriangle, MoveInTriangleRequest

if __name__ == "__main__":
    rospy.init_node('triangle_client_node')
    rospy.wait_for_service('/move_in_triangle')
    try:
        proxy = rospy.ServiceProxy('/move_in_triangle', MoveInTriangle)
        request = MoveInTriangleRequest()
        request.side = 2.0
        request.repetitions = 1
        result = proxy(request)
        print(result.success)
    except rospy.ServiceException as e:
        print(e)
