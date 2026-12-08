<?php
// xylem:job xylem:math.in_range
// xylem:function in_range_php

function in_range_php($x, $low, $high)
{
    return $low <= $x && $x <= $high;
}
