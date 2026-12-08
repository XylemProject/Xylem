# xylem:job xylem:physics.point_in_aabb
# xylem:function point_in_aabb_pl

sub point_in_aabb_pl {
    my ($px, $py, $ax, $ay, $aw, $ah) = @_;
    return $ax <= $px && $px <= $ax + $aw && $ay <= $py && $py <= $ay + $ah;
}
