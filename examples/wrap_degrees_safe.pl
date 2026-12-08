# xylem:job xylem:math.wrap_degrees_safe
# xylem:function wrap_degrees_safe_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub wrap_degrees_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub wrap_degrees_safe_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub wrap_degrees_safe_pl {
    my ($d) = @_;
    if (!(wrap_degrees_safe_pl_isfinite($d))) {
        return undef;
    }
    return wrap_degrees_safe_pl_pymod($d + 180, 360) - 180;
}
