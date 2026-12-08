<?php
// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_php

function look_direction_2d_php($from_x, $from_y, $to_x, $to_y)
{
    return atan2($to_y - $from_y, $to_x - $from_x);
}
