from marshmallow import Schema, fields, validate


class ProductSchema(Schema):
    """Schema untuk validasi dan serialisasi data produk."""
    # Field dump_only hanya muncul pada respons dan tidak bisa diisi dari input klien
    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    sku = fields.String(required=True, validate=validate.Length(min=5, max=50))
    is_active = fields.Boolean()
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class ProductCreateSchema(ProductSchema):
    """Schema untuk pembuatan produk (tanpa field read-only)."""
    pass


class ProductUpdateSchema(Schema):
    """Schema untuk pembaruan produk (SKU tidak dapat diubah)."""
    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(validate=validate.Length(max=500), allow_none=True)
    price = fields.Float(validate=validate.Range(min=0.01))
    is_active = fields.Boolean()