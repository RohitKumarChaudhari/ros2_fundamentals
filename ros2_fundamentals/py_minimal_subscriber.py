#! /usr/bin/env python3

"""
Description: 
    This ROS2 node subscribe to "Hello World" messages.

------
Publishing Topic:
    None

---------

Subscription Topics:
    The channel containing the "Hello World" messages
    /py_exmaple_topic -std_msgs/String

---------
Author: Rohit Kumar
Date: Mar 9, 2026

"""



import rclpy
from rclpy.node import Node

from std_msgs.msg import String

class MinmalPySubscriber(Node):
    def __init__(self):
        super().__init__("minimal_py_subscriber")

        self.subscriber = self.create_subscription(
            String, 
            'example_topic',
            self.listener_callback, 
            10
        )
    
    def listener_callback(self, msg):
        self.get_logger().info(f"I heard: '{msg.data}'")



def main(args=None):
    rclpy.init(args=args)
    minimal_py_subscriber = MinmalPySubscriber()

    rclpy.spin(minimal_py_subscriber)

    minimal_py_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()



