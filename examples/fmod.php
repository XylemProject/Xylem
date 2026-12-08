<?php
// xylem:job xylem:math.fmod
// xylem:function fmod_php

function fmod_php($x, $y)
{
    if (!(is_finite($x) && is_finite($y)) || $y == 0) {
        return null;
    }
    return fmod($x, $y);
}
