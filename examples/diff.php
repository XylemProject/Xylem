<?php
// xylem:job xylem:math.diff
// xylem:function diff_php

function diff_php($x, $y)
{
    return $x >= $y ? $x - $y : $y - $x;
}
