<?php
// xylem:job xylem:math.pow_safe
// xylem:function pow_safe_php

function pow_safe_php($base, $exponent)
{
    $e = (float)$exponent;
    if ($base < 0 && !(is_finite($e) && $e == floor($e))) {
        return 0.0;
    }
    return $base ** $exponent;
}
