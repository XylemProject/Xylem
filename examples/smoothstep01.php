<?php
// xylem:job xylem:math.smoothstep01
// xylem:function smoothstep01_php

function smoothstep01_php($t)
{
    return $t * $t * (3 - 2 * $t);
}
