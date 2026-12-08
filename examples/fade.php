<?php
// xylem:job xylem:math.fade
// xylem:function fade_php

function fade_php($t)
{
    return $t * $t * $t * ($t * ($t * 6 - 15) + 10);
}
