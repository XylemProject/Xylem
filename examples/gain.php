<?php
// xylem:job xylem:math.gain
// xylem:function gain_php

function gain_php($x)
{
    return $x < 0.5 ? 0.5 * (2 * $x) ** 0.5 : 1 - 0.5 * (2 * (1 - $x)) ** 0.5;
}
