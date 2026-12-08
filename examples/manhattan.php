<?php
// xylem:job xylem:math.manhattan
// xylem:function manhattan_php

function manhattan_php($x1, $y1, $x2, $y2)
{
    return abs($x2 - $x1) + abs($y2 - $y1);
}
