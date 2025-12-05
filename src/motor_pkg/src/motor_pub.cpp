#include "ros/ros.h"
#include "geometry_msgs/Twist.h"

int main(int argc, char **argv)
{
    
    ros::init(argc, argv, "motor_commander_shell");
    ros::NodeHandle nh;

    
    ros::Publisher pub = nh.advertise<geometry_msgs::Twist>("cmd_vel", 1000);

    ros::Rate loop_rate(100); 

    ROS_INFO("Jetson Motor Shell Started. Waiting for logic...");

    while (ros::ok())
    {
        geometry_msgs::Twist msg;

        // ---------------------------------------------------------
        //control logic
        // ---------------------------------------------------------
        
        msg.linear.x = 0.0;
        msg.angular.z = 0.0;

        
        pub.publish(msg);

        ros::spinOnce();
        loop_rate.sleep();
    }

    return 0;
}