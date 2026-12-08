<?php
// xylem:job xylem:math.step_unclamped
// xylem:function step_unclamped_php

function step_unclamped_php($edge, $x, $width)
{
    if ($width <= 0) {
        return null;
    }
    return (float)($x - $edge) / $width + 0.5;
}
