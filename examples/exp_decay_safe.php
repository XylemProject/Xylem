<?php
// xylem:job xylem:math.exp_decay_safe
// xylem:function exp_decay_safe_php

function exp_decay_safe_php($value, $rate, $t)
{
    if (!(is_finite($value) && is_finite($rate) && is_finite($t))) {
        return null;
    }
    if ($t < 0) {
        return null;
    }
    return $value * exp(-$rate * $t);
}
