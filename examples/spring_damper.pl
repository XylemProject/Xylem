# xylem:job xylem:physics.spring_damper
# xylem:function spring_damper_pl

sub spring_damper_pl {
    my ($current, $target, $velocity, $k, $damping, $dt) = @_;
    my $accel = $k * ($target - $current) - $damping * $velocity;
    my $new_velocity = $velocity + $accel * $dt;
    my $new_current = $current + $new_velocity * $dt;
    return ($new_current, $new_velocity);
}
