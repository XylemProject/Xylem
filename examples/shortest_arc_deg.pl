# xylem:job xylem:math.shortest_arc_deg
# xylem:function shortest_arc_deg_pl

use POSIX ();

# Python a % b: floor-mod with the sign of b (Perl's % is integer-only), CPython's float rule.
sub shortest_arc_deg_pl_pymod {
    my ($x, $y) = @_;
    my $m = POSIX::fmod($x, $y);
    if ($m != 0) {
        $m += $y if (($y < 0) xor ($m < 0));
    } else {
        $m = $y < 0 ? -0.0 : 0.0;
    }
    return $m;
}

sub shortest_arc_deg_pl {
    my ($a_, $b_) = @_;
    my $d = shortest_arc_deg_pl_pymod($b_ - $a_, 360);
    if ($d > 180) {
        $d -= 360;
    }
    return $d;
}
