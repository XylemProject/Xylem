# xylem:job xylem:math.square_wave_safe
# xylem:function square_wave_safe_pl

use POSIX ();

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub square_wave_safe_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub square_wave_safe_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub square_wave_safe_pl {
    my ($x) = @_;
    if (!(square_wave_safe_pl_isfinite($x))) {
        return undef;
    }
    return square_wave_safe_pl_pymod($x, 2) < 1 ? 1 : 0;
}
