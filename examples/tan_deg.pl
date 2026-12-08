# xylem:job xylem:math.tan_deg
# xylem:function tan_deg_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub tan_deg_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub tan_deg_pl {
    my ($d) = @_;
    if (tan_deg_pl_pymod($d, 180) == 90) {
        return undef;
    }
    return POSIX::tan($d * (3.141592653589793 / 180.0));
}
