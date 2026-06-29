from odoo import models, fields, api


class EstateProperty(models.Model):
    _name = "estate.property"
    _description = "Estate Property"

    name = fields.Char(required=True)
    description = fields.Text()
    postcode = fields.Char()
    date_availability = fields.Date(default=fields.Date.add(value = fields.Date.today(),months=3), copy=False)
    living_area = fields.Integer()
    garden_area = fields.Integer()
    garden = fields.Boolean()
    garage = fields.Boolean()
    garden_orientation = fields.Selection([
        ("north", "North"),
        ("south", "South"),
        ("east", "East"),
        ("west", "West"),
    ])
    facades = fields.Integer()
    selling_price = fields.Float(readonly=True, copy=False)
    expected_price = fields.Float(required=True)
    bedrooms = fields.Integer(default=2)
    active = fields.Boolean(default=True)
    state = fields.Selection([
        ("new", "New"),
        ("offer received", "Offer Received"),
        ("offer accepted", "Offer Accepted"),
        ("sold", "Sold"),
        ("cancelled", "Cancelled"),
    ], default="new", required=True, copy=False)
    property_type_id = fields.Many2one("estate.property.type", string="Property Type")
    salesman_id = fields.Many2one("res.users", string="Salesman", default=lambda self: self.env.user)
    buyer_id = fields.Many2one("res.partner", string="Buyer", copy=False)
    tag_ids = fields.Many2many("estate.property.tag", string="Tags")
    offer_ids = fields.One2many("estate.property.offer", "property_id", string="Offers")
    total_area = fields.Float(compute="_compute_total_area", readonly=True)
    maximum_price = fields.Float(compute="_compute_maximum_price", readonly=True)

    @api.depends("garden_area", "living_area")
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.garden_area + record.living_area
    
    @api.depends("offer_ids.price")
    def _compute_maximum_price(self):
        for record in self:
            record.maximum_price = max(record.offer_ids.mapped("price")) if record.offer_ids else 0
    
    @api.onchange("garden")
    def _onchange_garden(self):
        for record in self:
            if record.garden:
                record.garden_area = 10
                record.garden_orientation = "north"
            else:
                record.garden_area = 0
                record.garden_orientation = False
    
    
    
    