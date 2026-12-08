# xylem:job xylem:math.smoothstep_safe
# xylem:function smoothstep_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub smoothstep_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub smoothstep_safe_pl {
    my ($edge0, $edge1, $x) = @_;
    if (!(smoothstep_safe_pl_isfinite($edge0) && smoothstep_safe_pl_isfinite($edge1) && smoothstep_safe_pl_isfinite($x))) {
        return undef;
    }
    if ($edge0 == $edge1) {
        return undef;
    }
    my $t = ($x - $edge0) / ($edge1 - $edge0);
    if ($t < 0) {
        $t = 0;
    }
    if ($t > 1) {
        $t = 1;
    }
    return $t * $t * (3 - 2 * $t);
}
