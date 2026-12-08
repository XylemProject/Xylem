<?php
// xylem:job xylem:math.saw_wave_safe
// xylem:function saw_wave_safe_php

function saw_wave_safe_php($x)
{
    if (!(is_finite($x))) {
        return null;
    }
    return $x - (int)floor($x);
}
