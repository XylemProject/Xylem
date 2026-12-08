<?php
// xylem:job xylem:math.smootherstep01
// xylem:function smootherstep01_php

function smootherstep01_php($t)
{
    return $t * $t * $t * ($t * ($t * 6 - 15) + 10);
}
