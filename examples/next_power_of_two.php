<?php
// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_php

function next_power_of_two_php($n)
{
    $p = 1;
    while ($p < $n) {
        $p *= 2;
    }
    return $p;
}
