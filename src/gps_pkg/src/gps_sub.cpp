#include "ros/ros.h"
#include "sensor_msgs/NavSatFix.h"

// function (Callback)
void gpsCallback(const sensor_msgs::NavSatFix::ConstPtr& msg)
{
    double lat = msg->latitude;
    double lon = msg->longitude;
    double alt = msg->altitude;

    // print Coordinates
    ROS_INFO("Current Location -> Lat: [%f], Lon: [%f], Alt: [%f]", lat, lon, alt);
    
    
}

int main(int argc, char **argv)
{
    ros::init(argc, argv, "gps_subscriber_node");
    ros::NodeHandle n;
    //to be changed with real GPS topic name
    ros::Subscriber sub = n.subscribe("fix", 1000, gpsCallback);

    ROS_INFO("Navigation System (C++) Listening to GPS...");

    ros::spin();

    return 0;
}