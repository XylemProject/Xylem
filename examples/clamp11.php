<?php
// xylem:job xylem:math.clamp11
// xylem:function clamp11_php

function clamp11_php($x)
{
    if ($x < -1) {
        return -1;
    }
    if ($x > 1) {
        return 1;
    }
    return $x;
}
