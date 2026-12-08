# xylem:job xylem:physics.apply_drag
# xylem:function apply_drag_pl

sub apply_drag_pl {
    my ($velocity, $drag, $dt) = @_;
    return $velocity * (1 - $drag * $dt);
}
