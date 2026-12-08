<?php
// xylem:job xylem:math.dist
// xylem:function dist_php

function dist_php($x1, $y1, $x2, $y2)
{
    return hypot($x2 - $x1, $y2 - $y1);
}
