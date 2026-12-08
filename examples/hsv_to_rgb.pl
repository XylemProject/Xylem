# xylem:job xylem:render.hsv_to_rgb
# xylem:function hsv_to_rgb_pl

use POSIX ();

# Python float floor-mod (a % b): fmod, then shift into b's sign.
sub hsv_to_rgb_pl_pymod {
    my ($a, $b) = @_;
    my $m = POSIX::fmod($a, $b);
    if ($m != 0) {
        $m += $b if (($b < 0) xor ($m < 0));
    } else {
        $m = $b < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub hsv_to_rgb_pl {
    my ($h, $s, $v) = @_;
    return ($v, $v, $v) if $s == 0;
    $h = hsv_to_rgb_pl_pymod($h, 1.0) * 6.0;
    my $i = POSIX::floor($h);
    my $f = $h - $i;
    my $p = $v * (1.0 - $s);
    my $q = $v * (1.0 - $s * $f);
    my $t = $v * (1.0 - $s * (1.0 - $f));
    return ($v, $t, $p) if $i == 0;
    return ($q, $v, $p) if $i == 1;
    return ($p, $v, $t) if $i == 2;
    return ($p, $q, $v) if $i == 3;
    return ($t, $p, $v) if $i == 4;
    return ($v, $p, $q);
}
