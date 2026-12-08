<?php
// xylem:job xylem:math.lerp
// xylem:function lerp_php

function lerp_php($start, $end, $t)
{
    return $start + ($end - $start) * $t;
}
