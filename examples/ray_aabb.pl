# xylem:job xylem:physics.ray_aabb
# xylem:function ray_aabb_pl

use List::Util ();

sub ray_aabb_pl {
    my ($rx, $ry, $rdx, $rdy, $ax, $ay, $aw, $ah) = @_;
    my $t_min = 0.0;
    my $t_max = 9**9**9;    # inf
    if ($rdx == 0) {
        return -1.0 if $rx < $ax || $rx > $ax + $aw;
    } else {
        my $t1 = ($ax - $rx) / $rdx;
        my $t2 = ($ax + $aw - $rx) / $rdx;
        ($t1, $t2) = ($t2, $t1) if $t1 > $t2;
        $t_min = List::Util::max($t_min, $t1);
        $t_max = List::Util::min($t_max, $t2);
        return -1.0 if $t_min > $t_max;
    }
    if ($rdy == 0) {
        return -1.0 if $ry < $ay || $ry > $ay + $ah;
    } else {
        my $t1 = ($ay - $ry) / $rdy;
        my $t2 = ($ay + $ah - $ry) / $rdy;
        ($t1, $t2) = ($t2, $t1) if $t1 > $t2;
        $t_min = List::Util::max($t_min, $t1);
        $t_max = List::Util::min($t_max, $t2);
        return -1.0 if $t_min > $t_max;
    }
    return $t_min;
}
