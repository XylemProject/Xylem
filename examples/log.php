<?php
// xylem:job xylem:math.log
// xylem:function log_php

function log_php($x)
{
    if ($x <= 0) {
        return null;
    }
    return log($x);
}
