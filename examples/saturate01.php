<?php
// xylem:job xylem:math.saturate01
// xylem:function saturate01_php

function saturate01_php($x)
{
    $m = $x > 0 ? $x : 0;
    return $m < 1 ? $m : 1;
}
