<?php
// xylem:job xylem:math.sqrt_safe
// xylem:function sqrt_safe_php

function sqrt_safe_php($x)
{
    if ($x < 0) {
        return null;
    }
    return sqrt($x);
}
