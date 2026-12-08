# xylem:job xylem:math.trunc
# xylem:function trunc_pl

use POSIX ();

# Python a // b: CPython's float floor-division algorithm (exact for integer inputs too).
sub trunc_pl_floordiv {
    my ($x, $y) = @_;
    my $mod = POSIX::fmod($x, $y);
    my $div = ($x - $mod) / $y;
    $div -= 1.0 if $mod != 0 && (($y < 0) xor ($mod < 0));
    if ($div != 0) {
        my $fl = POSIX::floor($div);
        $fl += 1.0 if $div - $fl > 0.5;
        return $fl;
    }
    my $q = $x / $y;
    return ($q < 0 || ($q == 0 && atan2($q, -1) < 0)) ? -0.0 : 0.0;
}

# math.isfinite: inf - inf and nan - nan are nan, never 0.
sub trunc_pl_isfinite {
    my $v = shift;
    return ($v - $v) == 0;
}

sub trunc_pl {
    my ($x) = @_;
    if (!(trunc_pl_isfinite($x))) {
        return undef;
    }
    if ($x >= 0) {
        return trunc_pl_floordiv($x, 1);
    }
    return -(trunc_pl_floordiv(-$x, 1));
}
