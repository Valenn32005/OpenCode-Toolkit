package ar.edu.unq.desapp.apidomain.model;

public class Turno {
    private String dia;
    private String franja;
    private boolean habilitado;

    public Turno(String dia, String franja, boolean habilitado) {
        this.dia = dia;
        this.franja = franja;
        this.habilitado = habilitado;
    }

    public String getDia() {
        return dia;
    }

    public String getFranja() {
        return franja;
    }

    public boolean isHabilitado() {
        return habilitado;
    }
}