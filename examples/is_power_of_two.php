<?php
// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_php

function is_power_of_two_php($n)
{
    return $n > 0 && ($n & ($n - 1)) == 0;
}
