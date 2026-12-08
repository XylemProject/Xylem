<?php
// xylem:job xylem:math.pulse
// xylem:function pulse_php

function pulse_php($x, $low, $high)
{
    return ($low <= $x && $x <= $high) ? 1 : 0;
}
