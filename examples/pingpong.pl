# xylem:job xylem:math.pingpong
# xylem:function pingpong_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub pingpong_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub pingpong_pl {
    my ($x, $length) = @_;
    return abs(pingpong_pl_pymod($x, 2 * $length) - $length);
}
