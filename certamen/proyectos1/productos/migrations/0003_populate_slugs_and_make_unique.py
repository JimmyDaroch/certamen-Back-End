from django.db import migrations, models
from django.utils.text import slugify


def generate_unique_slugs(apps, schema_editor):
    Producto = apps.get_model('productos', 'Producto')
    # Use a simple but safe uniqueness strategy
    for p in Producto.objects.all():
        if p.slug:
            # assume already set
            continue
        base = slugify(p.nombre) or 'producto'
        slug = base
        counter = 1
        # check uniqueness within the model
        while Producto.objects.filter(slug=slug).exists():
            counter += 1
            slug = f"{base}-{counter}"
        p.slug = slug
        p.save(update_fields=['slug'])


class Migration(migrations.Migration):

    dependencies = [
        ('productos', '0002_categoria_proveedor_producto_slug_producto_categoria_and_more'),
    ]

    operations = [
        migrations.RunPython(generate_unique_slugs, reverse_code=migrations.RunPython.noop),
        migrations.AlterField(
            model_name='producto',
            name='slug',
            field=models.SlugField(max_length=200, unique=True),
        ),
    ]
