# xylem:job xylem:physics.apply_gravity
# xylem:function apply_gravity_pl

sub apply_gravity_pl {
    my ($velocity_y, $gravity, $dt) = @_;
    return $velocity_y + $gravity * $dt;
}
