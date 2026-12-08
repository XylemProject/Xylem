<?php
// xylem:job xylem:math.saturate_safe
// xylem:function saturate_safe_php

function saturate_safe_php($value)
{
    if (!(is_finite($value))) {
        return null;
    }
    if ($value < 0) {
        return 0;
    }
    if ($value > 1) {
        return 1;
    }
    return $value;
}
