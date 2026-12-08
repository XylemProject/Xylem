# xylem:job xylem:math.wrap_positive
# xylem:function wrap_positive_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub wrap_positive_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub wrap_positive_pl {
    my ($x, $period) = @_;
    return wrap_positive_pl_pymod($x, $period);
}
