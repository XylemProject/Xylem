<?php
// xylem:job xylem:math.sine_in_out
// xylem:function sine_in_out_php

function sine_in_out_php($t)
{
    return 0.5 * (1 - cos(M_PI * $t));
}
