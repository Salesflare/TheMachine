package computer.themachine.app

import computer.themachine.app.RobotWidgetLogic.Box

/**
 * The robot widget's movement: a blink now and then, a glance aside and his pose's own movement, with seconds of standing still
 * in between (drawable/robot_moves_*). Each starts from and ends on his still. Asleep he lies still.
 */
internal object RobotWidgetMoves {
    /** [picture]: what the pictures of this pose cover, in the face's own pixels. [seen]: all there is of him and his outline in any of them. */
    data class Move(val layout: Int, val picture: Box, val seen: Box)

    val ALL: Map<String, Move> = mapOf(
        "calm" to Move(R.layout.robot_pose_calm, Box(18.3f, 4.6f, 177.1f, 152.0f), Box(22.9f, 6.9f, 172.6f, 145.1f)),
        "coffee" to Move(R.layout.robot_pose_coffee, Box(18.3f, 4.6f, 153.7f, 152.0f), Box(22.9f, 6.9f, 149.1f, 145.1f)),
        "wiggle" to Move(R.layout.robot_pose_wiggle, Box(13.1f, 1.7f, 180.0f, 152.0f), Box(17.7f, 4.0f, 175.4f, 145.1f)),
        "read" to Move(R.layout.robot_pose_read, Box(17.7f, 3.4f, 167.4f, 152.0f), Box(22.3f, 5.7f, 162.9f, 145.1f)),
        "music" to Move(R.layout.robot_pose_music, Box(4.0f, -1.1f, 176.0f, 152.0f), Box(8.6f, 1.1f, 171.4f, 145.1f)),
        "plant" to Move(R.layout.robot_pose_plant, Box(18.3f, 4.6f, 198.3f, 152.0f), Box(22.9f, 6.9f, 193.7f, 145.1f)),
        "typing" to Move(R.layout.robot_pose_typing, Box(18.3f, 4.6f, 164.0f, 152.0f), Box(22.9f, 6.9f, 159.4f, 145.1f)),
        "think" to Move(R.layout.robot_pose_think, Box(18.3f, 4.6f, 153.7f, 152.0f), Box(22.9f, 6.9f, 149.1f, 145.1f)),
        "paper" to Move(R.layout.robot_pose_paper, Box(17.7f, 3.4f, 169.1f, 152.0f), Box(22.3f, 5.7f, 164.6f, 145.1f)),
        "butterfly" to Move(R.layout.robot_pose_butterfly, Box(18.3f, -5.7f, 172.6f, 152.0f), Box(22.9f, -3.4f, 168.0f, 145.1f)),
        "santa" to Move(R.layout.robot_pose_santa, Box(11.4f, -5.7f, 179.4f, 152.0f), Box(16.0f, -3.4f, 174.9f, 145.1f)),
        "party" to Move(R.layout.robot_pose_party, Box(13.1f, -4.6f, 180.0f, 152.0f), Box(17.7f, -2.3f, 175.4f, 145.1f)),
        "happy" to Move(R.layout.robot_pose_happy, Box(12.0f, -6.9f, 178.3f, 156.0f), Box(16.6f, -5.1f, 174.3f, 149.1f)),
    )
}
