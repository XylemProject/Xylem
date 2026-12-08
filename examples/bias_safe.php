<?php
// xylem:job xylem:math.bias_safe
// xylem:function bias_safe_php

function bias_safe_php($x, $bias)
{
    if (!(is_finite($x) && is_finite($bias))) {
        return null;
    }
    return $x ** (log($bias) / log(0.5));
}
