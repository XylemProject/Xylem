<?php
// xylem:job xylem:math.wrap_value
// xylem:function wrap_value_php

// Python a % b: floor-mod with the sign of b. Two ints stay int; otherwise CPython's float rule.
function wrap_value_php_pymod($a, $b)
{
    if (is_int($a) && is_int($b)) {
        $r = $a % $b;
        if ($r != 0 && (($r < 0) !== ($b < 0))) {
            $r += $b;
        }
        return $r;
    }
    $m = fmod($a, $b);
    if ($m != 0) {
        if (($b < 0) !== ($m < 0)) {
            $m += $b;
        }
    } else {
        $m = $b < 0 ? -0.0 : 0.0;
    }
    return $m;
}

function wrap_value_php($value, $low, $high)
{
    $span = $high - $low;
    if ($span == 0) {
        return $low;
    }
    $offset = $value - $low;
    return $low + wrap_value_php_pymod($offset, $span);
}
