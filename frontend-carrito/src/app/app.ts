import { Component, signal } from '@angular/core';
import { FormsModule } from '@angular/forms';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App {
  nombre = '';
  precio: number | null = null;
  cantidad: number | null = null;
  total = signal(0);

  agregarProducto() {
    if (this.nombre && this.precio && this.cantidad) {
      const subtotal = this.precio * this.cantidad;
      this.total.set(this.total() + subtotal);
      this.nombre = '';
      this.precio = null;
      this.cantidad = null;
    }
  }

  formatearTotal(): string {
    return this.total().toLocaleString('es-CO');
  }
}