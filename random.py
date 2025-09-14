import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.time = 0

    def create_twist(self, linear_x, angular_z):
        msg = Twist()
        msg.linear.x = linear_x
        msg.angular.z = angular_z
        return msg

    def get_twist_msg(self):
    	#drawing pi
    	#top of pi, length of 5
        if self.time < 5:
            msg = self.create_twist(1.0, 0.0)
        #rotate 90 degrees right
        elif self.time >= 5 and self.time < 7:
            msg = self.create_twist(0.0, -1.57)
        #right side of top, length of 0.8
        elif self.time >= 7 and self.time < 9:
            msg = self.create_twist(0.8, 0.0)
        #rotate 90 degrees right
        elif self.time >= 9 and self.time < 11:
            msg = self.create_twist(0.0, -1.57)
        #continue outline, length of 1
        elif self.time >= 11 and self.time < 13:
            msg = self.create_twist(1.0, 0.0)
        #rotate 120 degrees left
        elif self.time >= 13 and self.time < 15:
            msg = self.create_twist(0.0, 2.094)
        #right leg of pi, length of 5
        elif self.time >= 15 and self.time < 20:
            msg = self.create_twist(1.0, 0.0)
        #rotate 120 degrees right
        elif self.time >= 20 and self.time < 22:
            msg = self.create_twist(0.0, -2.094)
        #bottom of right leg, length of 1
        elif self.time >= 22 and self.time < 24:
            msg = self.create_twist(1.0, 0.0)
        #rotate 60 degrees right
        elif self.time >= 24 and self.time < 26:
            msg = self.create_twist(0.0, -1.047)
        #side of right leg, length of 5
        elif self.time >= 26 and self.time < 31:
            msg = self.create_twist(1.0, 0.0)            
        #rotate 60 degrees left
        elif self.time >= 31 and self.time < 33:
            msg = self.create_twist(0.0, 1.047)
        #underside of top of pi, length 2
        elif self.time >= 33 and self.time < 35:
            msg = self.create_twist(1.0, 0.0)       
        #rotate 90 degrees left
        elif self.time >= 35 and self.time < 37:
            msg = self.create_twist(0.0, 1.59)
        #left leg of pi, length of 4.5
        elif self.time >= 37 and self.time < 42:
            msg = self.create_twist(0.9, 0.0)             
        #rotate 90 degrees right
        elif self.time >= 42 and self.time < 44:
            msg = self.create_twist(0.0, -1.57)
        #bottom of left leg, length of 0.8
        elif self.time >= 44 and self.time < 46:
            msg = self.create_twist(0.8, 0.0)                
        #rotate 90 degrees right
        elif self.time >= 46 and self.time < 48:
            msg = self.create_twist(0.0, -1.57)
        #side of left leg, length of 4.5
        elif self.time >= 48 and self.time < 53:
            msg = self.create_twist(0.9, 0.0)    
        #rotate 90 degrees left
        elif self.time >= 53 and self.time < 55:
            msg = self.create_twist(0.0, 1.57)
        #finish underside of top, length of 0.6
        elif self.time >= 55 and self.time < 57:
            msg = self.create_twist(0.6, 0.0)  
        #rotate 90 degrees right
        elif self.time >= 57 and self.time < 59:
            msg = self.create_twist(0.0, -1.57)
        #left side of top, length of 0.8
        elif self.time >= 59 and self.time < 61:
            msg = self.create_twist(0.8, 0.0)
        #rotate 90 degrees right
        elif self.time >= 61 and self.time < 63:
            msg = self.create_twist(0.0, -1.57)
        #return to start to finish outline, length 2.7
        elif self.time >= 63 and self.time < 67:
            msg = self.create_twist(0.9, 0.0)
        #do nothing after finishing pi
        else:
            msg = self.create_twist(0.0, 0.0)
        return msg
    
    def timer_callback(self):
        msg = self.get_twist_msg()       
        self.publisher.publish(msg)
        self.time += 1
        print("time: {}".format(self.time))

def main(args=None):
    rclpy.init(args=args)

    turtle_controller = TurtleController()

    rclpy.spin(turtle_controller)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    turtle_controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
