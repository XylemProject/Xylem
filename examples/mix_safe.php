<?php
// xylem:job xylem:math.mix_safe
// xylem:function mix_safe_php

function mix_safe_php($a, $b, $t)
{
    if (!(is_finite($a) && is_finite($b) && is_finite($t))) {
        return null;
    }
    return $a + ($b - $a) * $t;
}
