<?php
// xylem:job xylem:math.clamp01
// xylem:function clamp01_php

function clamp01_php($x)
{
    if ($x < 0) {
        return 0;
    }
    if ($x > 1) {
        return 1;
    }
    return $x;
}
