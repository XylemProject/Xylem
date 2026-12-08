<?php
// xylem:job xylem:math.approach
// xylem:function approach_php

function approach_php($current, $target, $step)
{
    if ($step < 0) {
        $step = -$step;
    }
    if ($current < $target) {
        $next_value = $current + $step;
        if ($next_value > $target) {
            return $target;
        }
        return $next_value;
    }
    $next_value = $current - $step;
    if ($next_value < $target) {
        return $target;
    }
    return $next_value;
}
