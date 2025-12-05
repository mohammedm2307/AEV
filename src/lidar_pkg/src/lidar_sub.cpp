#include "ros/ros.h"
#include "sensor_msgs/LaserScan.h"
#include <algorithm> // for std::min_element
#include <vector>

void scanCallback(const sensor_msgs::LaserScan::ConstPtr& scan)
{
    // (Obstacle Detection)
    float min_dist = 100.0;
    
    
    for (float val : scan->ranges) {
        if (val < min_dist) min_dist = val;
    }

    ROS_INFO("Nearest Obstacle: [%f] meters", min_dist);

    if (min_dist < 0.5) {
        ROS_WARN("OBSTACLE TOO CLOSE!");
    }
}

int main(int argc, char **argv)
{
    ros::init(argc, argv, "lidar_subscriber_node");
    ros::NodeHandle n;
    // change "scan" to the real topic name
    ros::Subscriber sub = n.subscribe("scan", 1000, scanCallback);

    ROS_INFO("LiDAR Processor (C++) Started...");
    ros::spin();

    return 0;
}