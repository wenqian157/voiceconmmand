import compas_rrc as rrc
from compas.geometry import Frame, Point, Vector
import time
import socket

if __name__ == "__main__":

    HOST = "127.0.0.1"
    PORT = 5006

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((HOST, PORT))

    # Create Ros Client
    ros = rrc.RosClient()
    ros.run()

    # Create ABB Client
    abb = rrc.AbbClient(ros, "/rob1")
    print("Connected.")

    # Set tool
    abb.send(rrc.SetTool("toolCamGripper"))

    # Set speed [mm/s]
    speed = 50

    #HOME POSITION
    joints_home = rrc.RobotJoints([9.37, -14.46, 58.69, -5.84, 42.17, -48.72])
    ext_axes = rrc.ExternalAxes([])
    # Custom instruction
    done = done = abb.send(
        rrc.MoveToJoints(joints_home, ext_axes, speed=50, zone=rrc.Zone.FINE)
    )
    # Print feedback
    print("Feedback = ", done)

    #APPROACH PICK POSITION
    joints_approach_pick = rrc.RobotJoints([-9.66, 50.84, 4.39, 176.04, -33.36, -144.5])  # approach
    ext_axes = rrc.ExternalAxes([])
    done = abb.send(
        rrc.MoveToJoints(joints_approach_pick, ext_axes, speed=100, zone=rrc.Zone.FINE)
        )
    print("Feedback = ", done)

    # PICK POSITION
    frame_pick= Frame(point=Point(x=617.6954956054688, y=-121.32289123535156, z=-222.10362243652344), xaxis=Vector(x=0.667537104942516, y=0.7443618280053697, z=-0.017879668158808988), yaxis=Vector(x=0.7443289426874622, y=-0.6665034915419912, z=0.04180335919635993))

    done = abb.send(
            rrc.MoveToFrame(frame_pick, speed, rrc.Zone.FINE, rrc.Motion.LINEAR)
        )
    abb.send_and_wait(rrc.WaitTime(1))
    abb.send_and_wait(rrc.SetDigital("ABB_Scalable_IO_0_DO16", 1))
    abb.send_and_wait(rrc.WaitTime(1))

    print("Feedback = ", done)

    # APPROACH PICK POSITION
    frame_approach_pick = Frame(point=Point(x=618.9852905273438, y=-121.70631408691406, z=-81.49482727050781), xaxis=Vector(x=0.6677909901564623, y=0.7441216366916029, z=-0.01838976001099301), yaxis=Vector(x=0.7441051650474317, y=-0.6667364987664316, z=0.0420707090790578))

    done = abb.send_and_wait(
            rrc.MoveToFrame(frame_approach_pick, speed, rrc.Zone.FINE, rrc.Motion.LINEAR)
        )
    print("Feedback = ", done)

    # APPROACH PLACE POSITION
    joints_approach_place = rrc.RobotJoints([-20.79, 48.22, 32.58, 69.89, -110.14, -26.2])
    done = abb.send(
        rrc.MoveToJoints(joints_approach_place, ext_axes, speed=100, zone=rrc.Zone.FINE)
        )
    print("Feedback = ", done)

    # PLACE POSITION
    place_frame = Frame(
        point=Point(x=437.12750244140625, y=-611.6622314453125, z=383.64825439453125), 
        xaxis=Vector(x=0.9465889903496891, y=-0.18209866739913544, z=-0.26610027936891634), 
        yaxis=Vector(x=0.31551523420991867, y=0.3529520633128314, z=0.8808376569974035))
    done = abb.send(
            rrc.MoveToFrame(place_frame, speed, rrc.Zone.FINE, rrc.Motion.LINEAR)
        )
    abb.send_and_wait(rrc.WaitTime(1))
    # Stop
    abb.send(rrc.PrintText("Ready to continue? Press Play on pendant."))
    abb.send(rrc.Stop())

#region press to release 
    # execution resumes here after Play is pressed
    # abb.send(rrc.PrintText("Release..."))
    # abb.send_and_wait(rrc.WaitTime(1))
    # abb.send_and_wait(rrc.SetDigital("ABB_Scalable_IO_0_DO16", 0))
    # abb.send_and_wait(rrc.WaitTime(1))

    # print("Feedback = ", done)
#endregion

#region UDP for voicecommand
    while True:
        data, addr = sock.recvfrom(1024)
        if not data:
            break
        command = data.decode("utf-8")
        print(f"Received command: {command}")
        match command:
            case "release":
                # release tool
                abb.send(rrc.PrintText("Release..."))
                abb.send_and_wait(rrc.WaitTime(1))
                abb.send_and_wait(rrc.SetDigital("ABB_Scalable_IO_0_DO16", 0))
                abb.send_and_wait(rrc.WaitTime(1))
                print("Feedback = ", done)
                # break loop and continue
                sock.close()
                print("\nSocket Closed.")
                break
            case "stop":
                sock.close()
                print("\nSocket Closed.")
                break   
#endregion

    # APPrOACH PLACE POSITION
    frame_approach_place = Frame(
        point=Point(x=450.4229736328125, y=-428.1124267578125, z=305.3374938964844), 
        xaxis=Vector(x=0.9465889385476842, y=-0.18209912137494738, z=-0.26610015297560585), 
        yaxis=Vector(x=0.31551530887838863, y=0.3529522296443376, z=0.8808375636020899)
        )
    done = abb.send(
            rrc.MoveToFrame(frame_approach_place, speed, rrc.Zone.FINE, rrc.Motion.LINEAR)
        )
    
    #APPROACH PICK POSITION
    joints_approach_pick = rrc.RobotJoints([-9.66, 50.84, 4.39, 176.04, -33.36, -144.5])  # approach
    ext_axes = rrc.ExternalAxes([])
    done = abb.send_and_wait(
        rrc.MoveToJoints(joints_approach_pick, ext_axes, speed=100, zone=rrc.Zone.FINE)
        )
    print("Feedback = ", done)

    #HOME POSITION
    joints_home = rrc.RobotJoints([9.37, -14.46, 58.69, -5.84, 42.17, -48.72])
    ext_axes = rrc.ExternalAxes([])
    # Custom instruction
    done = done = abb.send_and_wait(
        rrc.MoveToJoints(joints_home, ext_axes, speed=50, zone=rrc.Zone.FINE)
    )
    # Print feedback
    print("Feedback = ", done)


    # End of Code
    print("Finished")


    # Close client
    ros.close()
    ros.terminate()

