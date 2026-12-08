# xylem:job xylem:render.rgb_to_hsv
# xylem:function rgb_to_hsv_pl

use POSIX ();
use List::Util ();

# Python float floor-mod (a % b): fmod, then shift into b's sign.
sub rgb_to_hsv_pl_pymod {
    my ($a, $b) = @_;
    my $m = POSIX::fmod($a, $b);
    if ($m != 0) {
        $m += $b if (($b < 0) xor ($m < 0));
    } else {
        $m = $b < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub rgb_to_hsv_pl {
    my ($r, $g, $b) = @_;
    my $high = List::Util::max($r, $g, $b);
    my $low = List::Util::min($r, $g, $b);
    return (0.0, 0.0, $high) if $high == $low;
    my $d = $high - $low;
    my $s = $d / $high;
    my $h;
    if ($high == $r) {
        $h = rgb_to_hsv_pl_pymod(($g - $b) / $d, 6.0);
    } elsif ($high == $g) {
        $h = ($b - $r) / $d + 2.0;
    } else {
        $h = ($r - $g) / $d + 4.0;
    }
    return ($h / 6.0, $s, $high);
}
