<?php
// xylem:job xylem:math.sine_in
// xylem:function sine_in_php

function sine_in_php($t)
{
    return 1 - cos($t * M_PI / 2);
}
