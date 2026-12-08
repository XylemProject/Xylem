# xylem:job xylem:math.smootherstep_safe
# xylem:function smootherstep_safe_pl

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub smootherstep_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub smootherstep_safe_pl {
    my ($edge0, $edge1, $x) = @_;
    if (!(smootherstep_safe_pl_isfinite($edge0) && smootherstep_safe_pl_isfinite($edge1) && smootherstep_safe_pl_isfinite($x))) {
        return undef;
    }
    if ($edge0 == $edge1) {
        return undef;
    }
    my $t = ($x - $edge0) / ($edge1 - $edge0);
    if ($t < 0) {
        return 0.0;
    }
    if ($t > 1) {
        return 1.0;
    }
    return $t * $t * $t * ($t * ($t * 6 - 15) + 10);
}
