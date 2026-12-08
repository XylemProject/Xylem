<?php
// xylem:job xylem:math.bias
// xylem:function bias_php

function bias_php($x, $bias)
{
    return $x ** (log($bias) / log(0.5));
}
