<?php
// xylem:job xylem:math.step
// xylem:function step_php

function step_php($edge, $x)
{
    if ($x < $edge) {
        return 0;
    }
    return 1;
}
