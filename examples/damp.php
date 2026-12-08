<?php
// xylem:job xylem:math.damp
// xylem:function damp_php

function damp_php($current, $target, $rate, $dt)
{
    return $current + ($target - $current) * (1 - exp(-$rate * $dt));
}
